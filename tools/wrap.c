// Linker path shim: rewrites the non-ASCII workspace prefix to the ASCII
// subst drive (X:) in direct args and in rustc @response files, because
// MinGW ld cannot open paths with non-ASCII bytes.
#include <windows.h>
#include <shellapi.h>
#include <stdio.h>
#include <stdlib.h>
#include <wchar.h>

static const wchar_t *GCC = L"C:\\mingw\\mingw64\\bin\\x86_64-w64-mingw32-gcc.exe";
static const wchar_t FROM[] = L"D:\\\u6587\u6863\\deepseek-harness\\default-workspace";
static const wchar_t TO[] = L"X:";

static wchar_t *dupw(const wchar_t *s) {
    size_t n = wcslen(s) + 1;
    wchar_t *d = malloc(n * sizeof(wchar_t));
    if (d) wmemcpy(d, s, n);
    return d;
}

static void quoted(const wchar_t *s, wchar_t *out) {
    wchar_t *p = out;
    *p++ = L'"';
    for (; *s; ++s) {
        if (*s == L'"') *p++ = L'\\';
        *p++ = *s;
    }
    *p++ = L'"';
    *p = 0;
}

// In-place-safe byte replacement: returns new buffer, sets *outlen.
static unsigned char *replace_bytes(unsigned char *buf, size_t len, const char *from, size_t flen,
                                    const char *to, size_t tlen, size_t *outlen) {
    size_t count = 0;
    for (size_t i = 0; i + flen <= len;) {
        if (memcmp(buf + i, from, flen) == 0) { count++; i += flen; } else i++;
    }
    size_t cap = len + 1 + count * (tlen + 1);
    unsigned char *out = malloc(cap);
    size_t o = 0;
    for (size_t i = 0; i < len;) {
        if (i + flen <= len && memcmp(buf + i, from, flen) == 0) {
            memcpy(out + o, to, tlen); o += tlen; i += flen;
        } else {
            out[o++] = buf[i++];
        }
    }
    out[o] = 0;
    *outlen = o;
    return out;
}

static wchar_t *rewrite_rsp(const wchar_t *arg) {
    const wchar_t *path = arg + 1; // skip '@'
    FILE *f = _wfopen(path, L"rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz <= 0 || sz > 8 * 1024 * 1024) { fclose(f); return NULL; }
    unsigned char *buf = malloc((size_t)sz + 8);
    size_t got = fread(buf, 1, (size_t)sz, f);
    fclose(f);

    // UTF-16 response file -> UTF-8
    if (got >= 2 && ((buf[0] == 0xFF && buf[1] == 0xFE) || (buf[1] == 0x00 && buf[0] != 0))) {
        int skip = (buf[0] == 0xFF) ? 2 : 0;
        int chars = (int)((got - skip) / 2);
        wchar_t *ws = malloc(((size_t)chars + 1) * sizeof(wchar_t));
        memcpy(ws, buf + skip, (size_t)chars * 2);
        ws[chars] = 0;
        int need = WideCharToMultiByte(CP_UTF8, 0, ws, chars, NULL, 0, NULL, NULL);
        unsigned char *nb = malloc((size_t)need + 4);
        WideCharToMultiByte(CP_UTF8, 0, ws, chars, (char *)nb, need, NULL, NULL);
        free(ws); free(buf);
        buf = nb; got = (size_t)need;
    }

    char from1[512], from2[512], to[8];
    WideCharToMultiByte(CP_UTF8, 0, FROM, -1, from1, 512, NULL, NULL);
    // escaped variant: double every backslash
    {
        size_t j = 0;
        for (size_t i = 0; from1[i] && j < 510; ++i) {
            if (from1[i] == '\\') from2[j++] = '\\';
            from2[j++] = from1[i];
        }
        from2[j] = 0;
    }
    strcpy(to, "X:");

    size_t l1, l2;
    unsigned char *p1 = replace_bytes(buf, got, from1, strlen(from1), to, strlen(to), &l1);
    unsigned char *p2 = replace_bytes(p1, l1, from2, strlen(from2), to, strlen(to), &l2);
    free(buf); free(p1);

    wchar_t tmp[512];
    _snwprintf(tmp, 512, L"X:\\build\\tmp\\rsp_%lu_%lu.txt", GetCurrentProcessId(), GetTickCount());
    FILE *o = _wfopen(tmp, L"wb");
    if (!o) { free(p2); return NULL; }
    fwrite(p2, 1, l2, o);
    fclose(o);
    free(p2);
    return dupw(tmp);
}

int wmain(void) {
    int n = 0;
    wchar_t **args = CommandLineToArgvW(GetCommandLineW(), &n);
    if (!args || n < 1) return 1;

    static wchar_t line[1 << 20];
    wchar_t *p = line;
    quoted(GCC, p);
    p += wcslen(p);

    for (int i = 1; i < n; ++i) {
        wchar_t *a = args[i];
        int is_rsp = (a[0] == L'@');
        if (is_rsp) {
            wchar_t *np = rewrite_rsp(a);
            if (np) a = np;
        } else if (wcsncmp(a, FROM, wcslen(FROM)) == 0) {
            wchar_t rew[8192];
            _snwprintf(rew, 8192, L"%s%s", TO, a + wcslen(FROM));
            a = rew;
        }
        *p++ = L' ';
        if (is_rsp) {
            *p++ = L'@';
            wcscpy(p, a);
            p += wcslen(p);
        } else {
            quoted(a, p);
            p += wcslen(p);
        }
    }
    *p = 0;

    STARTUPINFOW si = {0};
    PROCESS_INFORMATION pi = {0};
    si.cb = sizeof(si);
    if (!CreateProcessW(GCC, line, NULL, NULL, TRUE, 0, NULL, NULL, &si, &pi)) return 1;
    WaitForSingleObject(pi.hProcess, INFINITE);
    DWORD code = 1;
    GetExitCodeProcess(pi.hProcess, &code);
    CloseHandle(pi.hProcess);
    CloseHandle(pi.hThread);
    return (int)code;
}

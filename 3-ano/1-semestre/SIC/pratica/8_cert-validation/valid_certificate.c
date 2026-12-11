#include <stdio.h>
#include <time.h>
#include <openssl/pem.h>

#include <assert.h>

#include "valid_certificate.h"

int
valid_certificate( X509 * cert )
{
    ASN1_TIME *now;
    const ASN1_TIME * start;
    const ASN1_TIME * end;
    time_t utc;
    char time1[100], time2[100];
    BIO * mem;

    assert( cert != 0 );

    // Certificate times refer to UTC
    // Get current time in UTC

    ASN1_TIME_set( now, time(0));

    start = X509_get0_notBefore( cert );
    end = X509_get0_notAfter( cert );

    if (start == NULL || end == NULL) {
        return 0;
    }

    // ASN1_TIME_compare(a, b) devolve:
    // -1 se a < b
    //  0 se a == b
    //  1 se a > b
    // -2 em caso de erro
    int cmp_start = ASN1_TIME_compare( start, now );
    int cmp_end = ASN1_TIME_compare( now, end );

    // Válido se start <= now e now <= end
    if ((cmp_start == -1 || cmp_start == 0) && (cmp_end == -1 || cmp_end == 0)) {
        return 1;
    }

    return 0;
}

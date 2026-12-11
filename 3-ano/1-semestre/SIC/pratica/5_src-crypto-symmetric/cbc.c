// Helper file for SIC Lab on Symmetric Cryptography

#include <cstdint>
#include <stdint.h>
#include <memory.h>
#include <assert.h>

#include "aes.h"
#include "cbc.h"

void
aes128_cbc_enc( const void * ctx, const uint8_t * iv, const uint8_t * plaintext, const int plain_size, uint8_t * ciphertext )
{
    assert( ctx != 0 && iv != 0 && plaintext != 0 && ciphertext != 0);
    uint8_t buffer[AES128_BLOCK_SIZE];
    const uint8_t *prev_block = iv;
    for (int i =0; i < plain_size; i += AES128_BLOCK_SIZE){
        for (int j = 0; j < AES128_BLOCK_SIZE; j++){
            buffer[j] = plaintext[i+j] ^ prev_block[j];
        }
        aes128_block_enc(ctx, plaintext +i, ciphertext);
        prev_block = ciphertext +i;
    }

}

void
aes128_cbc_dec( const void * ctx, const uint8_t * iv, const uint8_t * ciphertext, const int cipher_size, uint8_t * plaintext )
{
    assert( ctx != 0 && iv != 0 && plaintext != 0 && ciphertext != 0);
    for (int i = 0; i < cipher_size; i++){
        aes128_block_dec(ctx, ciphertext +i, plaintext +i)
    }
}

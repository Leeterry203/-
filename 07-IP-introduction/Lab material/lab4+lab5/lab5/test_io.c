/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        test_io.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Exercise C1-C2 Local Tests
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **
 ** DATE:        2026-11-22
 **
 ************************************************************/

#include <stdio.h>
#include <string.h>
#include "receiver_io.h"
#include "test_alloc.h"

#define CHECK(test) do { if (!(test)) { \
    printf("FAIL line %d: %s\n", __LINE__, #test); return 1; } } while (0)

int main(void)
{
    PacketNode *head = NULL;
    CHECK(load_packets("fixtures/not_found.txt", &head) == RESULT_IO);
    CHECK(head == NULL && test_live_nodes() == 0);
    for (long allowance = 0; allowance < 3; ++allowance) {
        test_fail_after(allowance);
        CHECK(load_packets("fixtures/complete.txt", &head) == RESULT_MEMORY);
        CHECK(head == NULL && test_live_nodes() == 0);
    }
    test_fail_after(-1);
    CHECK(load_packets("fixtures/complete.txt", &head) == RESULT_OK);
    CHECK(head != NULL && test_live_nodes() == 3);
    CHECK(head->packet.header.sequence == 0);
    CHECK(head->next->packet.header.sequence == 1);
    CHECK(head->next->next->packet.header.sequence == 2);
    CHECK(head->next->next->next == NULL);
    PacketNode *original = head;
    CHECK(save_message("fixtures/a.txt/output.txt", head,
                       (const unsigned char *)"KEY", 3) == RESULT_IO);
    CHECK(head == original && test_live_nodes() == 3);

    /* Start with a longer file: saving must replace, not append. */
    FILE *stream = fopen("io-test-output.txt", "wb");
    CHECK(stream != NULL);
    CHECK(fputs("old contents that are longer than the message", stream) >= 0);
    CHECK(fclose(stream) == 0);
    CHECK(save_message("io-test-output.txt", head,
                       (const unsigned char *)"KEY", 3) == RESULT_OK);
    CHECK(head == original && test_live_nodes() == 3);
    stream = fopen("io-test-output.txt", "rb");
    CHECK(stream != NULL);
    unsigned char bytes[64];
    size_t length = fread(bytes, 1, sizeof bytes, stream);
    CHECK(length == 20 && memcmp(bytes, "Meet at the library.", 20) == 0);
    CHECK(!ferror(stream) && fclose(stream) == 0);
    free_packets(&head);
    CHECK(head == NULL && test_live_nodes() == 0);

    CHECK(load_packets("fixtures/empty.txt", &head) == RESULT_OK);
    CHECK(head == NULL);
    CHECK(save_message("io-test-output.txt", head,
                       (const unsigned char *)"KEY", 3) == RESULT_OK);
    stream = fopen("io-test-output.txt", "rb");
    CHECK(stream != NULL && fgetc(stream) == EOF);
    CHECK(!ferror(stream) && fclose(stream) == 0);
    CHECK(remove("io-test-output.txt") == 0);
    puts("PASS Lab 5 Exercise C1-C2");
    return 0;
}

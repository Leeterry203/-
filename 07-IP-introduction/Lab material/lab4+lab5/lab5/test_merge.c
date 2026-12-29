/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        test_merge.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Exercise B Local Tests
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **
 ** DATE:        2026-11-22
 **
 ************************************************************/

#include <stdio.h>
#include <string.h>
#include "receiver.h"
#include "test_alloc.h"
#define CHECK(test) do { if (!(test)) { \
    printf("FAIL line %d: %s\n", __LINE__, #test); return 1; } } while (0)

static DataPacket sample_packet(unsigned int sequence)
{
    DataPacket packet = {0};
    packet.header.sequence = sequence;
    packet.header.length = 1;
    packet.payload[0] = (unsigned char)(sequence + 10u);
    packet.checksum = (unsigned char)(sequence * 2u + 11u);
    return packet;
}

int main(void)
{
    /* Every ordered subset of sequences 0..4, paired with every other
     * subset: empty lists, both tie orders, all duplicates, and suffixes. */
    for (unsigned int a = 0; a < 32; ++a) {
        for (unsigned int b = 0; b < 32; ++b) {
            PacketNode *left = NULL, *right = NULL, *out = NULL;
            PacketNode *retained[5] = {NULL, NULL, NULL, NULL, NULL};
            test_fail_after(-1);
            for (unsigned int id = 0; id < 5; ++id) {
                DataPacket packet = sample_packet(id);
                if (a & (1u << id)) {
                    CHECK(append_packet(&left, &packet) == RESULT_OK);
                    retained[id] = find_packet(left, id);
                }
                if (b & (1u << id)) {
                    CHECK(append_packet(&right, &packet) == RESULT_OK);
                    if (retained[id] == NULL) retained[id] = find_packet(right, id);
                }
            }
            long calls = test_allocation_calls();
            test_fail_after(0); /* Merging must never attempt an allocation. */
            merge_packets(&left, &right, &out);
            CHECK(left == NULL && right == NULL);
            CHECK(test_allocation_calls() == calls);
            PacketNode *p = out;
            long count = 0;
            for (unsigned int id = 0; id < 5; ++id) {
                if (((a | b) & (1u << id)) == 0) continue;
                CHECK(p != NULL && p == retained[id]);
                CHECK(p->packet.header.sequence == id);
                CHECK(p->packet.header.length == 1);
                CHECK(p->packet.payload[0] == id + 10u);
                CHECK(p->packet.checksum == id * 2u + 11u);
                p = p->next;
                ++count;
            }
            CHECK(p == NULL && test_live_nodes() == count);
            free_packets(&out);
            CHECK(out == NULL && test_live_nodes() == 0);
        }
    }
    test_fail_after(-1);
    puts("PASS Lab 5 Exercise B");
    return 0;
}

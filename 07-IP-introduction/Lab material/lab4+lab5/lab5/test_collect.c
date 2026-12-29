/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        test_collect.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Exercise A Local Tests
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
    PacketNode *head = NULL;
    CHECK(find_packet(head, 0) == NULL);
    free_packets(&head);
    free_packets(&head);
    CHECK(head == NULL && test_live_nodes() == 0);

    DataPacket packet = sample_packet(0);
    test_fail_after(0);
    CHECK(append_packet(&head, &packet) == RESULT_MEMORY);
    CHECK(head == NULL && test_live_nodes() == 0);
    test_fail_after(-1);
    CHECK(append_packet(&head, &packet) == RESULT_OK);
    CHECK(head != NULL && head->next == NULL);
    PacketNode *first = head;
    packet.payload[0] = 99; /* The stored packet must be an independent copy. */
    CHECK(first->packet.payload[0] == 10);

    packet = sample_packet(2);
    CHECK(append_packet(&head, &packet) == RESULT_OK);
    PacketNode *middle = first->next;
    packet = sample_packet(5);
    CHECK(append_packet(&head, &packet) == RESULT_OK);
    PacketNode *last = middle->next;
    CHECK(head == first && last != NULL && last->next == NULL);
    CHECK(test_live_nodes() == 3);

    long calls = test_allocation_calls();
    CHECK(find_packet(head, 0) == first);
    CHECK(find_packet(head, 2) == middle);
    CHECK(find_packet(head, 5) == last);
    CHECK(find_packet(head, 1) == NULL);
    CHECK(find_packet(head, 99) == NULL);
    CHECK(test_allocation_calls() == calls);
    CHECK(head == first && first->next == middle && middle->next == last);
    CHECK(first->packet.header.sequence == 0 && first->packet.payload[0] == 10);
    CHECK(middle->packet.header.sequence == 2 && middle->packet.payload[0] == 12);
    CHECK(last->packet.header.sequence == 5 && last->packet.payload[0] == 15);
    CHECK(last->next == NULL);

    test_fail_after(0);
    packet = sample_packet(7);
    CHECK(append_packet(&head, &packet) == RESULT_MEMORY);
    CHECK(head == first && first->next == middle && middle->next == last);
    CHECK(last->next == NULL && test_live_nodes() == 3);
    test_fail_after(-1);

    packet = sample_packet(2);
    CHECK(append_packet(&head, &packet) == RESULT_OK);
    CHECK(find_packet(head, 2) == middle); /* First match, not the last one. */
    CHECK(last->next != NULL && last->next->next == NULL);
    calls = test_allocation_calls();
    free_packets(&head);
    CHECK(head == NULL && test_live_nodes() == 0);
    CHECK(test_allocation_calls() == calls);
    free_packets(&head);
    CHECK(head == NULL && test_live_nodes() == 0);
    packet = sample_packet(9);
    packet.header.length = PAYLOAD_SIZE;
    for (unsigned int i = 0; i < PAYLOAD_SIZE; ++i)
        packet.payload[i] = (unsigned char)(i * 17u);
    packet.checksum = 201;
    DataPacket original = packet;
    CHECK(append_packet(&head, &packet) == RESULT_OK);
    memset(&packet, 0, sizeof packet);
    CHECK(head != NULL && head->next == NULL);
    CHECK(head->packet.header.sequence == original.header.sequence);
    CHECK(head->packet.header.length == original.header.length);
    CHECK(memcmp(head->packet.payload, original.payload, PAYLOAD_SIZE) == 0);
    CHECK(head->packet.checksum == original.checksum);
    free_packets(&head);
    CHECK(head == NULL && test_live_nodes() == 0);
    puts("PASS Lab 5 Exercise A");
    return 0;
}

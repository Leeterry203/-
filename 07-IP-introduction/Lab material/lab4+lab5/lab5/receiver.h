/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        receiver.h
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Student Linked List Interface
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-22
 **
 ************************************************************/

#ifndef RECEIVER_H
#define RECEIVER_H
#include <stdlib.h>
#include "../lab4/courier.h"
#ifdef TEST_ALLOCATOR
#include "test_alloc.h"
#endif
typedef struct PacketNode{
   DataPacket packet;
   struct PacketNode *next;
}PacketNode;

/* TODO A1: Write the complete struct and typedef for PacketNode.
 * Use PacketNode as both the structure tag and typedef name.
 * Members: packet stores one DataPacket; next points to another node of
 * the same structure type. The final link is NULL. */
Result append_packet(PacketNode **head,const DataPacket *packet/* TODO: declare parameters */);
PacketNode *find_packet(PacketNode *head,unsigned int sequence/* TODO: declare parameters */);
void free_packets(PacketNode **head/* TODO: declare parameters */);
/* TODO A5: After implementing A2-A4 in collect.c, write declarations for
 * append_packet, find_packet, and free_packets. Match the return types,
 * parameter types/order, and const qualifiers of your definitions.
 * End each declaration with a semicolon. No function bodies belong here. */
void merge_packets(PacketNode **left,PacketNode **right,PacketNode **out);
/* TODO B: Declare merge_packets after implementing Exercise B.
 * Determine its parameters from the task and supplied test calls.
 * main is written in receive.c and is not declared in this header. */
#endif

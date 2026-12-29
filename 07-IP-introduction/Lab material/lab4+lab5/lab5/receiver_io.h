/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        receiver_io.h
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Student File Interface
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-22
 **
 ************************************************************/

#ifndef RECEIVER_IO_H
#define RECEIVER_IO_H
#include "receiver.h"

Result load_packets(const char *path, PacketNode **head);
/* TODO C1: Declare load_packets, returning Result. Infer its parameters
 * from receiver_io.c and test_io.c; match your definition. */

/* C2: The save_message declaration and parameters are supplied. */
Result save_message(const char *path, const PacketNode *head,
                    const unsigned char *key, size_t key_length);
#endif

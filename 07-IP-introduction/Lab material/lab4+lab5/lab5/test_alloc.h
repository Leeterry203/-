/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        test_alloc.h
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Supplied Test Allocation Interface
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **
 ** DATE:        2026-11-05
 **
 ************************************************************/

#ifndef TEST_ALLOC_H
#define TEST_ALLOC_H
#include <stddef.h>

void *test_malloc(size_t size);

void test_free(void *p);

void test_fail_after(long successful_allocations);

long test_live_nodes(void);

long test_allocation_calls(void);
#ifdef TEST_ALLOCATOR
#define malloc test_malloc
#define free test_free
#endif
#endif

/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        test_alloc.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Supplied Allocation Failure Support
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **
 ** DATE:        2026-11-05
 **
 ************************************************************/

#include <stdlib.h>
#include "test_alloc.h"
#undef malloc
#undef free
static long allowance = -1;
static long live = 0;
static long calls = 0;

void *test_malloc(size_t size)
{
    ++calls;
    if (allowance == 0) return NULL;
    if (allowance > 0) --allowance;
    void *p = malloc(size);
    if (p != NULL) ++live;
    return p;
}

void test_free(void *p)
{
    if (p != NULL) --live;
    free(p);
}

void test_fail_after(long n) { allowance = n; }

long test_live_nodes(void) { return live; }

long test_allocation_calls(void) { return calls; }

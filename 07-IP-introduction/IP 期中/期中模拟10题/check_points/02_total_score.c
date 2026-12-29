/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        02_total_score.c
 **
 ** DESCRIPTION: UESTCHN1005 - Debugger Tutorial Check Point 2
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-10-29
 **
 ************************************************************/

#include <stdio.h>

/* This program deliberately contains a boundary error.
 * Pause before every array read and check the index first.
 * Input and output code is supplied; no keyboard input is required.
 */
int main(void)
{
    const int scores[] = {72, 85, 90, 68, 96};
    const int count = 5;
    int total = 0;

    for (int i = 0; i <= count; i++) {
        total += scores[i];
    }

    printf("Total score: %d\n", total);
    return 0;
}

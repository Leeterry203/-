/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        01_average_score.c
 **
 ** DESCRIPTION: UESTCHN1005 - Debugger Tutorial Check Point 1
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-10-29
 **
 ************************************************************/

#include <stdio.h>

/* This program deliberately contains one logic error.
 * Use the debugger to investigate it before changing the calculation.
 * Input and output code is supplied; no keyboard input is required.
 */
int main(void)
{
    int total = 411;
    double average1 = total / 5;
    double average2 = total / 5.0;
    double average3 = (double)total / 5;

    printf("Average1: %.2f\n", average1);
    printf("Average2: %.2f\n", average2);
    printf("Average3: %.2f\n", average3);
    return 0;
}

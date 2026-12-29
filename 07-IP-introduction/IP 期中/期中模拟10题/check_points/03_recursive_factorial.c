/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        03_recursive_factorial.c
 **
 ** DESCRIPTION: UESTCHN1005 - Debugger Tutorial Check Point 3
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
 * Follow the active calls and the values returned to their callers.
 * The supported input range is 0 to 12 inclusive.
 */
long long factorial(int n)
{
    if (n == 0) {
        return 0;
    }

    long long smaller = factorial(n - 1);
    long long result = n * smaller;
    return result;
}

int main(void)
{
    int number = 4;
    long long answer = factorial(number);

    printf("%d! = %lld\n", number, answer);
    return 0;
}

/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        rotate.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 2 Exercise D Rotation
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-10-08
 **
 ************************************************************/

#include "image.h"

/**************************************************************
 * Function: rotate_clockwise
 * Rotates an image 90 degrees clockwise.
 *
 * input: The input image.
 * output: The rotated image.
 * n: The size of the square image.
 *
 * returns: void
 **************************************************************/
void rotate_clockwise(
    const int input[][MAX_SIZE],
    int output[][MAX_SIZE],
    int n
)
{
    int i,j;
    for(i=0;i<n;i++){
        for(j=0;j<n;j++){
            output[i][j]=input[n-1-j][i];
        }
    }
    // YOUR CODE HERE
}

/**************************************************************
 * Function: rotate_counterclockwise
 * Rotates an image 90 degrees counterclockwise.
 *
 * input: The input image.
 * output: The rotated image.
 * n: The size of the square image.
 *
 * returns: void
 **************************************************************/
void rotate_counterclockwise(
    const int input[][MAX_SIZE],
    int output[][MAX_SIZE],
    int n
)
{
    int i,j;
    for(i=0;i<n;i++){
        for(j=0;j<n;j++){
            output[i][j]=input[j][n-1-i];
        }
    }
    // YOUR CODE HERE
}

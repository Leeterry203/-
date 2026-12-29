/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        brightness.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 2 Exercise C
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
 * Function: adjust_brightness
 * Adjusts the brightness of an image.
 *
 * input: The input image.
 * output: The adjusted image.
 * rows: The number of rows in the image.
 * cols: The number of columns in the image.
 * change: The amount to change the brightness by.
 *
 * returns: void
 **************************************************************/
void adjust_brightness(
    const int input[][MAX_SIZE],
    int output[][MAX_SIZE],
    int rows,
    int cols,
    int change
)
{
    int i,j;
    for(i=0;i<rows;i++){
        for(j=0;j<cols;j++){
            output[i][j]=input[i][j]+change;
            if(output[i][j]>255){output[i][j]=255;}
            else if(output[i][j]<0){output[i][j]=0;}
        }
    }
    // YOUR CODE HERE
}

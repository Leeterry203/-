/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        main.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 2 Exercise E Application
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-10-22
 **
 ************************************************************/

#include <stdio.h>
#include "image.h"

/**************************************************************
 * Function: main
 * The main function for the image processing application.
 * returns: 0 on successful completion.
 **************************************************************/
int main(void)
{   
    int i,j;
    int size,change,direction;
    scanf("%d %d %d",&size,&change,&direction);
    int image1[MAX_SIZE][MAX_SIZE];
    int image2[MAX_SIZE][MAX_SIZE];
    int adjusted[MAX_SIZE][MAX_SIZE];
    int rotated[MAX_SIZE][MAX_SIZE];
    int output[MAX_SIZE][MAX_SIZE];
    if(size<1||size>MAX_SIZE){
        printf("Invalid image input.\n");
        return 0;
    }
    else if(change<-255||change>255){
        printf("Invalid image input.\n");
        return 0;

    }
    else if(direction!=1&&direction!=-1){
        printf("Invalid image input.\n");
        return 0;
    }
    else{
int valid = 1;
for (i = 0; i < size; i++) {
    for (j = 0; j < size; j++) {
        scanf("%d", &image1[i][j]);

        if (image1[i][j] < 0 || image1[i][j] > 255) {
            valid = 0;
        }
    }
}

for (i = 0; i < size; i++) {
    for (j = 0; j < size; j++) {
        scanf("%d", &image2[i][j]);

        if (image2[i][j] < 0 || image2[i][j] > 255) {
            valid = 0;
        }
    }
}

if (!valid) {
    printf("Invalid image input.\n");
    return 0;
}
    blend_images(
    image1,
    image2,
    output,
    size,
    size
    );
    adjust_brightness(
    output,
    adjusted,
    size,
    size,
    change
);  if(direction==-1){
    rotate_counterclockwise(
    adjusted,
    rotated,
    size
);} else if(direction==1){
    rotate_clockwise(
    adjusted,
    rotated,
    size
);
}
print_image(rotated, size, size);
    
}
  return 0;
    // YOUR CODE HERE
}

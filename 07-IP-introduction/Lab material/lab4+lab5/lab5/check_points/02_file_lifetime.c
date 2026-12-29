/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        02_file_lifetime.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Check Point 2 File Lifetime
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-05
 **
 ************************************************************/

#include <stdio.h>

int main()
{
    FILE *p;
    char buffer[128];
    p=fopen("fixtures/empty.txt","r");
    if(p==NULL){
        return 1;
    }
    if(fgets(buffer,sizeof(buffer),p)==NULL){
        fclose(p);
        return 1;
    }
    printf("%s",buffer);
    if(fclose(p)!=0){
        return 1;
    }
    return 0;
    /* TODO:
     * 1. Open fixtures/empty.txt for reading (mode "r").
     * 2. Read its first line into a 128-byte buffer and print it unchanged.
     * 3. Close the opened file, even if reading failed.
     * Return 0 on success; 1 on open, read, or close failure.
     * Expected output: META 0 0 followed by a newline. No prompts. */
}

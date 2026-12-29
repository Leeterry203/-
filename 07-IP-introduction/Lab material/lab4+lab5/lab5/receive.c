/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        receive.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Exercise D Receiver Main
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-22
 **
 ************************************************************/

#include <stdio.h>
#include <string.h>
#include "receiver_io.h"
#include "../lab4/support.h"

/**************************************************************
 * Function: main
 * Connects the list operations and file functions to recover a message.
 * The parameters, argument checks, final output, and exit code are supplied.
 * Complete the middle workflow: load, merge, save, and release.
 *
 * input:
 *     Command-line arguments: first input path, second input path,
 *     output path, and a nonempty key, in that order. No keyboard prompts.
 *     There must be five arguments including the executable name.
 *     Choose an output file separate from both inputs, preferably a new
 *     filename. For example, a.txt and ./a.txt name the same file. Using
 *     these as input and output can overwrite the packets with plaintext.
 *     The supplied checks reject an empty key and output path strings
 *     identical to either input. They cannot detect all file aliases.
 *
 * output:
 *     Supplied: wrong argument count prints the usage line; an empty key
 *     or repeated output path prints "RESULT INVALID". After the workflow,
 *     the supplied footer prints "RESULT " followed by result_name(result)
 *     and a newline, e.g. "RESULT OK" or "RESULT IO". Print nothing extra.
 *
 * returns: EXIT_SUCCESS after saving successfully; EXIT_FAILURE otherwise.
 **************************************************************/
int main(int argc, char *argv[])
{
    /* Supplied: check the command line before opening any file. */
    if (argc != 5) {
        puts("Usage: receive a.txt b.txt output.txt key");
        return EXIT_FAILURE;
    }
    if (argv[4][0] == '\0' || strcmp(argv[3], argv[1]) == 0 ||
        strcmp(argv[3], argv[2]) == 0) {
        puts("RESULT INVALID");
        return EXIT_FAILURE;
    }
    
    PacketNode *first=NULL;
    PacketNode *second=NULL;
    PacketNode *merged=NULL;
    Result result;
    /* TODO D SETUP: Declare three list heads, all initially NULL.
     * Declare a Result variable named result for the supplied footer. */
    result=load_packets(argv[1],&first);
    if(result==RESULT_OK){
        result=load_packets(argv[2],&second);
    }
    /* TODO D LOAD: Load the first input (argv[1]), storing its status in
     * result. Only on RESULT_OK, load the second input (argv[2]) and update
     * result. Pass each empty head's address to load_packets. */
    if(result==RESULT_OK){
        merge_packets(&first,&second,&merged);
    
    result=save_message(argv[3],merged,(const unsigned char*)argv[4],strlen(argv[4]));
    };
    /* TODO D MERGE AND SAVE: Only after both loads succeed, merge the
     * inputs, then save the merged list to argv[3]. Use argv[4] as the key:
     * convert it to const unsigned char * and use strlen for its length.
     * Store save_message's returned status in result. */
     free_packets(&first);
     free_packets(&second);
     free_packets(&merged);
    /* TODO D CLEANUP: Release all three lists, including after a failed
     * load or save. Each file function closes its own stream. */

    /* Supplied: report the final status exactly once and return. */
    printf("RESULT %s\n", result_name(result));
    return result == RESULT_OK ? EXIT_SUCCESS : EXIT_FAILURE;
}

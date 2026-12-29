/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        receiver_io.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Exercise C1-C2 File Operations
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-22
 **
 ************************************************************/

#include <stdio.h>
#include "receiver_io.h"
#include "../lab4/support.h"

/* Infer load_packets' parameters from the code and test_io.c.
 * The supplied body uses path and head. save_message's parameters are given.
 * Complete the file-operation and append TODOs. The DATA-reading loop,
 * parsing, read-error checks, and decryption stay supplied. */

/**************************************************************
 * Function: load_packets
 * Loads DATA records into a new list. The DATA-reading loop, parsing,
 * and partial-list cleanup are supplied.
 * Prints nothing.
 *
 * input:
 *     An input path and the address of an empty head (path and head below).
 *
 * returns: RESULT_OK on success; RESULT_IO on file failure,
 *          RESULT_FORMAT on invalid records, or RESULT_MEMORY if allocation
 *          fails. On failure, the supplied cleanup leaves the head NULL.
 **************************************************************/
Result load_packets(const char *path,PacketNode**head/* TODO: declare parameters */)
{
    *head = NULL;
    FILE *stream;
    stream=fopen(path,"r");
    if(stream==NULL){
        return RESULT_IO;
    }
    /* TODO C1 OPEN: Open path for text reading. If opening fails,
     * return RESULT_IO before trying to read or close the stream. */

    char line[RECORD_LINE_CAPACITY];
    Record record;
    Result result = RESULT_OK;

    if(fgets(line,sizeof(line),stream)==NULL){
        result=RESULT_FORMAT;
    }
    /* TODO C1 READ: Read the first line into line using its full capacity.
     * If no line can be read, set result to RESULT_FORMAT. */

    if (result == RESULT_OK &&
        (parse_record(line, &record) != RESULT_OK || record.type != RECORD_META))
        result = RESULT_FORMAT;
    /* Supplied: read each DATA line while the previous operation succeeded.
     * Complete the append call inside this loop. */
    while (result == RESULT_OK && fgets(line, sizeof line, stream) != NULL) {
        /* Supplied: parse one DATA line. */
        if (parse_record(line, &record) != RESULT_OK || record.type != RECORD_DATA) {
            result = RESULT_FORMAT;
            break;
        }
        result=append_packet(head,&record.data);
        /* TODO C1 APPEND: Append the parsed record's data packet to the list.
         * Store the returned status in result so allocation failure stops
         * the loop and reaches the supplied cleanup. */
    }
    if (ferror(stream)) result = RESULT_IO;
    if(fclose(stream)!=0){
        result=RESULT_IO;
    }
    /* TODO C1 CLOSE: Close the opened stream, including on read/parse failure.
     * If closing fails, set result to RESULT_IO. */

    if (result != RESULT_OK) free_packets(head);
    return result;
}

/**************************************************************
 * Function: save_message
 * Writes the recovered bytes. Traversal and decryption are supplied.
 * Borrows the list without changing or freeing nodes. Prints nothing.
 *
 * input:
 *     Output path, list head, key bytes, and key length
 *     (path, head, key, and key_length below). The key is nonempty.
 *
 * returns: RESULT_OK on success; RESULT_IO on open, write, or close failure.
 *          The list remains owned by the caller on every path.
 **************************************************************/
Result save_message(const char *path, const PacketNode *head,
                    const unsigned char *key, size_t key_length)
{
    FILE *stream;
    stream=fopen(path,"wb");
    if(stream==NULL){
        return RESULT_IO;
    }
    /* TODO C2 OPEN: Open path for binary writing, replacing old contents.
     * If opening fails, return RESULT_IO. */

    Result result = RESULT_OK;
    for (const PacketNode *p = head; p != NULL; p = p->next) {
        /* Supplied: recover one packet's plaintext and byte count. */
        unsigned char plain[PAYLOAD_SIZE];
        size_t count = p->packet.header.length;
        size_t offset = (size_t)p->packet.header.sequence * PAYLOAD_SIZE;
        decrypt_bytes(p->packet.payload, plain, count, key, key_length, offset);

        size_t written=fwrite(plain,1,count,stream);
        if(written<count){
           result=RESULT_IO;
           break;
        }
        /* TODO C2 WRITE: Write exactly count bytes from plain with fwrite.
         * If fewer bytes are written, set result to RESULT_IO and stop
         * this loop. The bytes are not a null-terminated string. */
    }
    if(fclose(stream)!=0){
        result=RESULT_IO;
    }
    /* TODO C2 CLOSE: Close the opened stream, even after a write failure.
     * If closing fails, set result to RESULT_IO. */

    return result;
}

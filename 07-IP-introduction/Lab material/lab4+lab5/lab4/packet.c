/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        packet.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 4 Exercise B Message Packing
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-05
 **
 ************************************************************/

#include "courier.h"

/* B2: Use the B1 interface table to fill all three parameter lists.
 * Each function definition must match its declaration in courier.h. */

/**************************************************************
 * Function: packet_checksum
 * Calculates the checksum from the sequence bytes, length, and valid
 * payload. Ignores unused payload slots and the stored checksum. Prints
 * nothing.
 *
 * input:
 *     packet: A readable packet with sequence 0--65535 and length
 *              1--PAYLOAD_SIZE; the packet is not modified.
 *
 * returns: The checksum as an unsigned byte, modulo 256.
 **************************************************************/
unsigned char packet_checksum(const DataPacket *packet/* TODO: declare parameters */)
{
    unsigned int sum=0u;
    sum+=packet->header.sequence &0xFFu;
    sum+=(packet->header.sequence >>8u)&0xFFu;
    sum+=packet->header.length;
    for(size_t i=0;i<packet->header.length;i++){
        sum+=packet->payload[i];
    }
    return (unsigned char)(sum & 0xFFu);
    /* TODO B2.1: Sum the low and high sequence bytes, length, and only the
     * valid payload bytes; return the low 8 bits. No structure-byte casts. */
}

/**************************************************************
 * Function: build_packet
 * Builds one encrypted DATA packet with its header, zero-filled unused
 * payload, and checksum. All pointer arguments are valid. Failure leaves
 * *out unchanged; the function prints nothing.
 *
 * input:
 *     message: The readable original message, containing message_length bytes.
 *     message_length: The message byte count; counts above MAX_MESSAGE_BYTES
 *              are invalid.
 *     key: The readable key bytes.
 *     key_length: The number of key bytes; zero is invalid.
 *     sequence: The zero-based packet number; it must identify an existing
 *              packet.
 *     out: The writable destination packet, filled only on success.
 *
 * returns: RESULT_OK on success; RESULT_INVALID for an oversized message,
 *          empty key, or nonexistent sequence, including every sequence for
 *          an empty message.
 **************************************************************/
Result build_packet(const unsigned char *message,size_t message_length,const unsigned char *key,size_t key_length,
    unsigned int sequence,DataPacket *out/* TODO: declare parameters */)
{
    if(message_length>MAX_MESSAGE_BYTES||key_length==0u){
        return RESULT_INVALID;
    }
    size_t packet_count=(message_length+PAYLOAD_SIZE-1u)/PAYLOAD_SIZE;
    if((size_t)sequence>=packet_count){
        return RESULT_INVALID;
    }
    size_t start=(size_t)sequence*PAYLOAD_SIZE;
    size_t length=message_length-start;
    if(length>PAYLOAD_SIZE){
        length=PAYLOAD_SIZE;
    }
    DataPacket temp={0};
    temp.header.sequence=sequence;
    temp.header.length=(unsigned int)length;
    encrypt_bytes(message+start,temp.payload,length,key,key_length,start);
    temp.checksum=packet_checksum(&temp);
    *out=temp;
    return RESULT_OK;
    /* TODO B2.2: Validate bounds/key length/sequence before writing out.
     * Build a zero-initialised temporary, encrypt with global offset,
     * fill its checksum, then assign it to out. Failure leaves out unchanged. */
}

/**************************************************************
 * Function: build_records
 * Builds one META record followed by the encrypted DATA records in sequence
 * order. An empty message produces only META. All pointers are valid.
 * In each produced record, all unused members have value zero: every
 * data field/payload slot for META, and both meta fields for DATA.
 * Failure leaves the record array unchanged; no terminal or file I/O is
 * performed.
 *
 * input:
 *     message: The readable original message, containing message_length bytes.
 *     message_length: The total byte count, at most MAX_MESSAGE_BYTES.
 *     key: The readable key bytes.
 *     key_length: The number of key bytes; zero is invalid.
 *     records: The writable array receiving the records on success.
 *     capacity: The number of available Record slots, including the META slot.
 *     record_count: The writable output count; reset to zero on entry and set
 *              to the actual record count on success.
 *
 * returns: RESULT_INVALID for an oversized message or empty key, checked
 *          before capacity; RESULT_CAPACITY for insufficient slots;
 *          RESULT_OK otherwise.
 **************************************************************/
Result build_records(const unsigned char *message, size_t message_length,
                     const unsigned char *key, size_t key_length,
                     Record *records, size_t capacity,
                     size_t *record_count)/* TODO: declare parameters */
{
     *record_count = 0;

    if (message_length > MAX_MESSAGE_BYTES || key_length == 0u) {
        return RESULT_INVALID;
    }

    size_t packet_count =
        (message_length + PAYLOAD_SIZE - 1u) / PAYLOAD_SIZE;

    size_t required_count = packet_count + 1u;

    if (capacity < required_count) {
        return RESULT_CAPACITY;
    }

    Record meta = {0};
    meta.type = RECORD_META;
    meta.meta.total_bytes = (unsigned int)message_length;
    meta.meta.packet_count = (unsigned int)packet_count;

    records[0] = meta;

    for (size_t i = 0; i < packet_count; ++i) {
        DataPacket packet;

        Result result =
            build_packet(message, message_length,
                         key, key_length,
                         (unsigned int)i, &packet);

        if (result != RESULT_OK) {
            return result;
        }

        Record data = {0};
        data.type = RECORD_DATA;
        data.data = packet;

        records[i + 1u] = data;
    }

    *record_count = required_count;
    return RESULT_OK;
}
    /* TODO B2.3: Set *record_count to zero. Reject invalid length/empty key;
     * reject insufficient capacity before writing records. Write META,
     * then DATA in order using build_packet. Set all unused record fields
     * to zero, including META's data and DATA's meta. No terminal/file I/O. */


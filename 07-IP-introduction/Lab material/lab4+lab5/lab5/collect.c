/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        collect.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Exercise A Basic List Operations
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-22
 **
 ************************************************************/

#include "receiver.h"

/**************************************************************
 * Function: append_packet
 * Creates a node containing a copy of one packet and appends it to the
 * list. Handles an empty list. Prints nothing.
 *
 * input:
 *     A caller-owned list, possibly empty, and one packet to copy.
 *     The packet remains owned by the caller. All pointers are valid.
 *
 * returns: RESULT_OK on success; RESULT_MEMORY if allocation fails,
 *          leaving the original list unchanged.
 **************************************************************/
Result append_packet(PacketNode **head,const DataPacket *packet/* TODO: declare parameters */)
{
    PacketNode *node=malloc(sizeof *node);
    if(node==NULL){
        return RESULT_MEMORY;
    }
    node->packet=*packet;
    node->next=NULL;
    if(*head==NULL){
        *head=node;
    }else{
        PacketNode *tail=*head;
        while(tail->next!=NULL){
            tail=tail->next;
        }
        tail->next=node;
    }
    return RESULT_OK;
    /* TODO A2: Allocate one node with malloc and check the result. Copy the
     * packet and set the new node's next to NULL. On an empty list, update
     * the caller's head. Otherwise, change only the old tail's next link.
     * Keep every existing node's address and packet contents. */
}

/**************************************************************
 * Function: find_packet
 * Finds the first packet with a given sequence. Borrows the list without
 * modifying links, packet contents, or the caller's head. Prints nothing.
 *
 * input:
 *     A list, possibly empty, and a sequence to search for.
 *
 * returns: The matching node's address, or NULL if no match exists.
 **************************************************************/
PacketNode *find_packet(PacketNode *head,unsigned int sequence/* TODO: declare parameters */)
{
    PacketNode *current=head;
    while(current!=NULL){
        if(current->packet.header.sequence == sequence){
           return current;
        }
        current=current->next;
    }
    return NULL;
    /* TODO A3: Traverse through next links. Return the first matching
     * node, or NULL after reaching the end. Do not allocate or free. */
}

/**************************************************************
 * Function: free_packets
 * Releases every node once and clears the caller's head. Prints nothing.
 *
 * input:
 *     A caller-owned heap list, possibly empty. All pointers are valid.
 *
 * returns: void
 **************************************************************/
void free_packets(PacketNode **head/* TODO: declare parameters */)
{
    PacketNode *current=*head;
    while(current!=NULL){
        PacketNode *next=current->next;
        free(current);
        current=next;
    }
    *head=NULL;
    /* TODO A4: Save each next link before calling free on its node.
     * Release the entire list and leave the caller's head NULL.
     * The tests track node ownership through malloc and free. */
}

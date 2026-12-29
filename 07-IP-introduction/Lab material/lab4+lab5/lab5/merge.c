/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        merge.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Exercise B Merge Ordered Lists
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
 * Function: merge_packets
 * Moves nodes from two increasing lists into one increasing list, keeping
 * one node per sequence. On a tie, keeps the left node and frees the right
 * node. Uses no new allocation. Prints nothing.
 *
 * input:
 *     Two disjoint, caller-owned heap lists, each with unique sequences,
 *     and an empty destination list. The three head variables are distinct.
 *     Matching sequences across inputs have identical packet contents.
 *     All pointers are valid. Either or both input lists may be empty.
 *
 * returns: void. Both input heads become NULL; the destination owns all
 *          retained nodes. Required time complexity: O(n + m).
 **************************************************************/
void merge_packets(PacketNode **left,PacketNode **right,PacketNode **out/* TODO: declare parameters */)
{
    PacketNode temp={0};
    PacketNode *tail=&temp;
    while(*left!=NULL&&*right!=NULL){
        unsigned int leftSequence=(*left)->packet.header.sequence;
        unsigned int rightSequence=(*right)->packet.header.sequence;
    
    PacketNode *need=NULL;
    if(leftSequence<rightSequence){
        need=*left;
        *left=need->next;//right*->next error
    }
    else if(leftSequence>rightSequence){
        need=*right;
        *right=need->next;
    }else{
        need=*left;
        *left=need->next;
        PacketNode *temporary=*right;
        *right=(*right)->next;
        free(temporary);
    }
    tail->next=need;
    tail=need;
  }
    if(*left !=NULL){
        tail->next=*left;
    }
    else if(*right!=NULL){
        tail->next=*right;
    }
    else{
        tail->next=NULL;
    }
    *left=NULL;
    *right=NULL;
    *out=temp.next;
    /* TODO B: Compare the current sequences and move existing nodes into
     * the result. Handle equal sequences, empty inputs, and the remaining
     * suffix. Clear both input heads. Do not copy packets into new nodes. */
}

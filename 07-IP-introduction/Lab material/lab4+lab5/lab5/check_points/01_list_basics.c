/************************************************************
 ** COPYRIGHT (c) 2026 Glasgow College Hainan, UESTC.
 **
 ** NAME:        01_list_basics.c
 **
 ** DESCRIPTION: UESTCHN1005 - Lab 5 Check Point 1 Linked List Basics
 **
 ** AUTHOR:      Wang, Ziyang
 **              Xie, Shuangyang
 **              YOUR NAME HERE
 **
 ** DATE:        2026-11-05
 **
 ************************************************************/

#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
typedef struct Node{
    int value;
    struct Node*next;
}Node;

/* TODO TYPE: Write the complete struct and typedef for Node.
 * Use Node as both the structure tag and typedef name.
 * Members: value stores an int; next points to another node of this type. */

int main(void)
{
    const int values[] = {10, 20, 30};
    Node*head=NULL;
    Node*tail=NULL;
    for(int i=0;i<3;i++){
        Node*node=malloc(sizeof(*node));
        if(node==NULL){
            while(head != NULL){
                Node *next=head->next;
                free(head);
                head=next;
            }
            return EXIT_FAILURE;
        }
        node->value=values[i];
        node->next=NULL;
        if(head==NULL){
            head=node;
        }
        else{
            tail->next=node;
        }
        tail=node;

    }
    /* TODO CREATE: For each value, allocate one node and append it.
     * Check malloc before using the result. On allocation failure, release
     * all nodes already created and return EXIT_FAILURE. */

    /* Verification: saved addresses are aliases, not extra nodes. */
    assert(head != NULL && head->value == 10);
    assert(head->next != NULL && head->next->value == 20);
    assert(head->next->next != NULL && head->next->next->value == 30);
    assert(tail == head->next->next && tail->next == NULL);
    Node *original[] = {head, head->next, tail};
    puts("PASS create");

    int count = 0;
    int sum = 0;
    Node *current=head;
    while(current!=NULL){
        count++;
        sum+=current->value;
        current=current->next;
    }
    /* TODO TRAVERSE: Follow links from head, count nodes, and sum values.
     * Do not change head, tail, or any link. */

    assert(count == 3 && sum == 60);
    assert(head == original[0] && tail == original[2]);
    puts("PASS traverse");

    const int targets[] = {20, 10, 30, 99};
    Node *expected[] = {original[1], original[0], original[2], NULL};
    for (int i = 0; i < 4; ++i) {
        Node *found = NULL;
        Node *current=head;
        while(current != NULL&&current->value!=targets[i]){
            current = current->next;
        }
        found=current;
        /* TODO FIND: Search from head for targets[i]. Store the address of
         * the first match in found; leave it NULL if absent. Follow links;
         * do not use original or expected to implement the search. */

        assert(found == expected[i]);
        assert(head == original[0] && tail == original[2]);
    }
    puts("PASS find");

    /* Each case uses a temporary head. Cases 0 and 1 use all three nodes;
     * case 2 is empty; case 3 borrows just the final node, whose link is NULL.
     * The main list is restored by case 1 before deletion begins. */
    for (int trial = 0; trial < 4; ++trial) {
        Node *work = trial < 2 ? head : (trial == 2 ? NULL : original[2]);
        Node *previous=NULL;
        Node *current=work;
        while(current!=NULL){
            Node *next=current->next;
            current->next=previous;
            previous=current;
            current=next;
        }
        work=previous;
        /* TODO REVERSE: Reverse the list beginning at work in place.
         * Leave work pointing to its new head. Preserve each node's value.
         * Do not allocate or free, and do not use original for relinking. */

        if (trial < 2) {
            Node *scan = work;
            for (int j = 0; j < 3; ++j) {
                int index = trial == 0 ? 2 - j : j;
                assert(scan == original[index]);
                assert(scan->value == values[index]);
                scan = scan->next;
            }
            assert(scan == NULL);
            head = work;
        } else {
            assert(work == (trial == 2 ? NULL : original[2]));
            if (work != NULL) assert(work->next == NULL);
        }
    }
    assert(head == original[0] && head->next == original[1]);
    assert(head->next->next == original[2]);
    puts("PASS reverse");

    /* tail was useful during creation. Clear this optional alias now;
     * the remaining operations use head only. */
    tail = NULL;
    const int delete_targets[] = {99, 20, 10, 30, 99};
    for (int i = 0; i < 5; ++i) {
        int removed = 0;
        Node *previous=NULL;
        Node *current=head;
        while(current != NULL && current->value!=delete_targets[i]){
            previous=current;
            current=current->next;
        }
        if(current!=NULL){
            if(previous==NULL){
                head=current->next;
            }
            else{
                previous->next=current->next;
            }
            free(current);
            removed=1;
        }
        /* TODO DELETE: Find the first node matching delete_targets[i].
         * Unlink and free it, then set removed to 1. If absent, keep removed
         * at 0 and leave the list unchanged. Handle deleting the head. */

        assert(removed == (i > 0 && i < 4));
        if (i == 0) {
            assert(head != NULL && head->value == 10);
            assert(head->next != NULL && head->next->value == 20);
            assert(head->next->next != NULL && head->next->next->value == 30);
            assert(head->next->next->next == NULL);
        } else if (i == 1) {
            assert(head != NULL && head->value == 10);
            assert(head->next != NULL && head->next->value == 30);
            assert(head->next->next == NULL);
        } else if (i == 2) {
            assert(head != NULL && head->value == 30 && head->next == NULL);
        } else {
            assert(head == NULL);
        }
    }
    puts("PASS delete");
    puts("PASS Check Point 1");
    return EXIT_SUCCESS;
}

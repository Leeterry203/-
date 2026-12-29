#include <stdio.h>
int main(){
    int numerator1,denominator1,numerator2,denominator2;
    char op;
    int condition=1;
    scanf("%d %d %c %d %d",&numerator1,&denominator1,&op,&numerator2,&denominator2);
    int numerator,denominator;
    if(denominator1==0||denominator2==0){
           printf("Error: Invalid fraction.\n"); 
           condition=0;
           return 0;
        }
    switch (op){
        case '+':
        numerator=numerator1*denominator2+numerator2*denominator1;
        denominator=denominator1*denominator2;
        break;
        case'-':
        numerator=numerator1*denominator2-numerator2*denominator1;
        denominator=denominator1*denominator2;
        break;
        case'*':
        numerator=numerator1*numerator2;
        denominator=denominator1*denominator2;
        break;
        case'/':
        
        if(numerator2==0){
            printf("Error: Division by zero.\n");
            condition=0;
            return 0;
        }
        else{
            numerator=numerator1*denominator2;
            denominator=denominator1*numerator2;
        }break;
    }
    if(denominator<0){denominator=-denominator;
    numerator=-numerator;}
    if(condition){ printf("%d/%d\n",numerator,denominator);}
    return 0;
}
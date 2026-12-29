#include <stdio.h>
int main(){
    long long number;
    scanf("%lld",&number);
    if(number<0){number=-number;}
    int max_count=1;
    int current_count=1;
    int last_digit=-1;
    int first_time=1;
    while(number>0){
        int current_digit=number%10;
        if(first_time){
            last_digit=current_digit;
            first_time=0;
        }
        else{
            if(current_digit==last_digit){
            current_count++;
            }
            else{
                current_count=1;
            }
        }
            if(current_count>max_count){
            max_count=current_count;
            
        
        }
        last_digit=current_digit;
        number/=10;
    }
    printf("%d\n",max_count);
    return 0;
}
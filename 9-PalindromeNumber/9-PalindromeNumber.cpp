// Last updated: 12/28/2026, 10:59:11 PM
class Solution {
public:
    bool isPalindrome(int x) {
        if(x<0){
            return false;
        }
        int copy=x;
        long long ans=0;
        while(x>0){
            int mod=x%10;
            ans=ans*10+mod;
            x=x/10;
        }
        if(ans==copy){
            return true;
        }
        else{
            return false;
        }
    }
};
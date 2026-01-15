 
#include <iostream>
#include <unordered_set>
#include <algorithm>
#include <string>

int lengthOfLongestSubstring(std::string s) {
    if(s.empty()){
        return 0;
    }
    int longest = 0;
    std::unordered_set<char> seen;
    auto first = s.begin();
    auto last = s.begin() + 1;
    seen.insert(*first);
    while(last != s.end()){
        if(seen.find(*last) == seen.end()){
            seen.insert(*last);
        } else {
            int size = last - first;
            longest = std::max(longest, size);
            while(*first != *last){
                seen.erase(*first);
                ++first;
            }
            ++first;
        }
        ++last;
    }

    longest = std::max(longest, static_cast<int>(last - first));
    return longest;
}


int main(int argc, char **argv){
    int res = lengthOfLongestSubstring("abcabcbb");
    std::cout << res << "\n\n";
}
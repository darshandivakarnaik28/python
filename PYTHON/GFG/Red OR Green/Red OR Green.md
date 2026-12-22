Given a string s of length n, made up of only uppercase characters 'R' and 'G', where 'R' stands for Red and 'G' stands for Green. Find the minimum number of characters need to be changed so that the entire string becomes of the same colour.

Examples:

Input: s = "RGRGR"
Output: 2
Explanation: We need to change only the 2nd and 4th(1-index based) characters to 'R', so that the whole string becomes the same colour.
Input: s = "GGGGGGR"
Output: 1
Explanation: We need to change only the last character to 'G' to make the string same-coloured.
Constraints:

1 ≤ s.size() ≤ 105
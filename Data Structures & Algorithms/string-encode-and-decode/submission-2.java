class Solution {

    public String encode(List<String> strs) {
        StringBuilder encoded = new StringBuilder();
        for (String str : strs)
            encoded.append(str.length()).append("#").append(str);
        return encoded.toString();
    }

    public List<String> decode(String str) {
        List<String> ret = new ArrayList<>();
        int i = 0;
        while (i < str.length()) {
            int j = i;
            while (str.charAt(j) != '#') 
                j++;
            int length = Integer.parseInt(str.substring(i, j));
            i = j + length + 1;
            ret.add(str.substring(j+1, i));
        }
        return ret;
    }
}

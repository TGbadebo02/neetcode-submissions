class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        int n = nums1.length;
        int m = nums2.length;
        double answer = 0.0;

        List<Integer> list = new ArrayList<>();

        for(int i = 0; i < n; i++){
            list.add(nums1[i]);
        }

        for(int i = 0; i < m; i++){
            list.add(nums2[i]);
        }

        Collections.sort(list);

        if(list.size() % 2  != 0){
            answer = (double) list.get(list.size() / 2); 
        }else{
            int midIndex = list.size() / 2;
            double median1 = (double) list.get(midIndex);
            double median2 = (double) list.get(midIndex - 1);
            answer = (median1 + median2) / 2;
        }

        return answer;
    }
}

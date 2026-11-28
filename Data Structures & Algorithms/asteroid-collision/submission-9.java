class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        //invalid base case.
        if(asteroids.length < 2 || asteroids.length > 10000){
            return new int[0];
        }

        Stack<Integer> stack = new Stack<>();

        for(int asteroid : asteroids){
          while(!stack.isEmpty() && stack.peek() > 0 && asteroid < 0){
            int diff = asteroid + stack.peek();

            if(diff < 0){
                stack.pop();
            }
            else if(diff > 0){
                asteroid = 0;
            }else{
                stack.pop();
                asteroid = 0;
            }
          }

          if(asteroid != 0){
            stack.push(asteroid);
          }
        }

        return stack.stream().mapToInt(i -> i).toArray();
    }
}
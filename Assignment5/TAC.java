import java.util.Scanner;
import java.util.Stack;

 class TACGenerator {

    static int tempCount = 1;

    // Check precedence
    static int precedence(char op) {
        if (op == '+' || op == '-') return 1;
        if (op == '*' || op == '/') return 2;
        return 0;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter expression: ");
        String expr = sc.next();

        Stack<String> values = new Stack<>();
        Stack<Character> ops = new Stack<>();

        for (int i = 0; i < expr.length(); i++) {
            char ch = expr.charAt(i);

            // If operand
            if (Character.isLetterOrDigit(ch)) {
                values.push(String.valueOf(ch));
            }

            // If operator
            else if (ch == '+' || ch == '-' || ch == '*' || ch == '/') {
                while (!ops.isEmpty() && precedence(ops.peek()) >= precedence(ch)) {
                    String val2 = values.pop();
                    String val1 = values.pop();
                    char op = ops.pop();

                    String temp = "t" + tempCount++;
                    System.out.println(temp + " = " + val1 + " " + op + " " + val2);

                    values.push(temp);
                }
                ops.push(ch);
            }
        }

        while (!ops.isEmpty()) {
            String val2 = values.pop();
            String val1 = values.pop();
            char op = ops.pop();

            String temp = "t" + tempCount++;
            System.out.println(temp + " = " + val1 + " " + op + " " + val2);

            values.push(temp);
        }
    }
}

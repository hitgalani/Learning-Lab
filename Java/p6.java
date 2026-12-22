public class p6{
    public static void main(String[] args) {
        int a, b;
        a = 9;
        b = 10;

        System.out.println("AND (&) Value: " + (a & b));
        System.out.println("AND (&) Binary: " + Integer.toBinaryString(a & b));

        System.out.println("OR (|) Value: " + (a | b));
        System.out.println("OR (|) Binary: " + Integer.toBinaryString(a | b));

        System.out.println("XOR (^) Value: " + (a ^ b));
        System.out.println("XOR (^) Binary: " + Integer.toBinaryString(a ^ b));

        System.out.println("Value of b: " + b);
        System.out.println("Binary of b: " + Integer.toBinaryString(b));

        System.out.println("NOT (~) Value: " + (~b));
        System.out.println("NOT (~) Binary: " + Integer.toBinaryString(~b));

        System.out.println("Left Shift (<<) Value: " + (a << b));
        System.out.println("Left Shift (<<) Binary: " + Integer.toBinaryString(a << b));

        System.out.println("Right Shift (>>) Value: " + (a >> b));
        System.out.println("Right Shift (>>) Binary: " + Integer.toBinaryString(a >> b));

        System.out.println("Unsigned Right Shift (>>>) Value: " + (a >>> b));
        System.out.println("Unsigned Right Shift (>>>) Binary: " + Integer.toBinaryString(a >>> b));
    }
}

public class dome {
    public static void main(String args[]) {
        if (args.length == 0) {
            System.err.println("Usage: java dome <message>");
            System.exit(2);
        }
        System.out.println(args[0]);
    }
}

package designpatterns.singleton.with_dp;

public class Main {

    public static void main(String[] args) {

        AppConfig config1 = AppConfig.getInstance();

        AppConfig config2 = AppConfig.getInstance();

        config1.displayConfig();

        System.out.println();

        config2.displayConfig();

        System.out.println();

        System.out.println("Are both objects same? " + (config1 == config2));
    }
}
package designpatterns.singleton.without_dp;

public class Main {

    public static void main(String[] args) {

        AppConfig config1 = new AppConfig(
                "E-Commerce App",
                "jdbc:mysql://localhost:3306/ecommerce",
                "root"
        );

        AppConfig config2 = new AppConfig(
                "E-Commerce App",
                "jdbc:mysql://localhost:3306/ecommerce",
                "root"
        );

        config1.displayConfig();

        System.out.println();

        config2.displayConfig();

        System.out.println();

        System.out.println("Are both objects same? " + (config1 == config2));
    }
}

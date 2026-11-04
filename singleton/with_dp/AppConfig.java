package designpatterns.singleton.with_dp;

public class AppConfig {

    private static AppConfig instance;

    private String applicationName;
    private String databaseUrl;
    private String username;

    private AppConfig() {
        applicationName = "E-Commerce App";
        databaseUrl = "jdbc:mysql://localhost:3306/ecommerce";
        username = "root";
    }

    public static AppConfig getInstance() {

        if (instance == null) {
            instance = new AppConfig();
        }

        return instance;
    }

    public void displayConfig() {
        System.out.println("Application: " + applicationName);
        System.out.println("Database URL: " + databaseUrl);
        System.out.println("Username: " + username);
    }
}

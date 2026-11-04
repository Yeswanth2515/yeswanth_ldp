package designpatterns.singleton.without_dp;

public class AppConfig {

    private String applicationName;
    private String databaseUrl;
    private String username;

    public AppConfig(String applicationName, String databaseUrl, String username) {
        this.applicationName = applicationName;
        this.databaseUrl = databaseUrl;
        this.username = username;
    }

    public void displayConfig() {
        System.out.println("Application: " + applicationName);
        System.out.println("Database URL: " + databaseUrl);
        System.out.println("Username: " + username);
    }
}

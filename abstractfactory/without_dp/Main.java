package designpatterns.abstractfactory.without_dp;

public class Main {

    public static void main(String[] args) {

        String theme = "dark";

        Button button;
        Checkbox checkbox;

        if (theme.equalsIgnoreCase("light")) {

            button = new LightButton();
            checkbox = new LightCheckbox();

        } else {

            button = new DarkButton();
            checkbox = new DarkCheckbox();
        }

        button.render();
        checkbox.render();
    }
}
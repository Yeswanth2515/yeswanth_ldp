package designpatterns.abstractfactory.with_dp;

public class Main {

    public static void main(String[] args) {

        UIFactory factory = new DarkUIFactory();

        Button button = factory.createButton();
        Checkbox checkbox = factory.createCheckbox();

        button.render();
        checkbox.render();
    }
}
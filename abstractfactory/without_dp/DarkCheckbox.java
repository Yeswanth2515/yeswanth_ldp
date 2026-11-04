package designpatterns.abstractfactory.without_dp;

public class DarkCheckbox implements Checkbox {

    @Override
    public void render() {
        System.out.println("Rendering Dark Checkbox");
    }
}
package designpatterns.abstractfactory.without_dp;

public class LightCheckbox implements Checkbox {

    @Override
    public void render() {
        System.out.println("Rendering Light Checkbox");
    }
}
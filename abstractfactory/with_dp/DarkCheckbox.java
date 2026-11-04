package designpatterns.abstractfactory.with_dp;

public class DarkCheckbox implements Checkbox {

    @Override
    public void render() {
        System.out.println("Rendering Dark Checkbox");
    }
}
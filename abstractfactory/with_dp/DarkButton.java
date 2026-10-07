package designpatterns.abstractfactory.with_dp;

public class DarkButton implements Button {

    @Override
    public void render() {
        System.out.println("Rendering Dark Button");
    }
}
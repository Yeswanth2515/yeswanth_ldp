package designpatterns.abstractfactory.without_dp;

public class DarkButton implements Button {

    @Override
    public void render() {
        System.out.println("Rendering Dark Button");
    }
}
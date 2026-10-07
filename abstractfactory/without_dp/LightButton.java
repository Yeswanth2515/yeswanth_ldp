package designpatterns.abstractfactory.without_dp;

public class LightButton implements Button {

    @Override
    public void render() {
        System.out.println("Rendering Light Button");
    }
}
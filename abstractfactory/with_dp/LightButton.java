package designpatterns.abstractfactory.with_dp;

public class LightButton implements Button {

    @Override
    public void render() {
        System.out.println("Rendering Light Button");
    }
}
package designpatterns.decorator.with_dp;

public class HelmetDecorator extends CricketKitDecorator {

    public HelmetDecorator(CricketKit cricketKit) {
        super(cricketKit);
    }

    @Override
    public String getDescription() {
        return cricketKit.getDescription() + ", Helmet";
    }

    @Override
    public double getCost() {
        return cricketKit.getCost() + 1500.0;
    }
}
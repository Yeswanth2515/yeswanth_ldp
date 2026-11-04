package designpatterns.decorator.with_dp;

public class GlovesDecorator extends CricketKitDecorator {

    public GlovesDecorator(CricketKit cricketKit) {
        super(cricketKit);
    }

    @Override
    public String getDescription() {
        return cricketKit.getDescription() + ", Batting Gloves";
    }

    @Override
    public double getCost() {
        return cricketKit.getCost() + 1000.0;
    }
}
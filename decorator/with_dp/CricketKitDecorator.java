package designpatterns.decorator.with_dp;

public abstract class CricketKitDecorator implements CricketKit {

    protected final CricketKit cricketKit;

    public CricketKitDecorator(CricketKit cricketKit) {
        this.cricketKit = cricketKit;
    }
}
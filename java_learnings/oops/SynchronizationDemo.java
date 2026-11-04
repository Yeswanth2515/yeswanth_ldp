package oops;
class Counter {

    private int count = 0;

    public void increment() {

        synchronized(this) {

            count++;
        }

        System.out.println(
                Thread.currentThread().getName()
                + " : "
                + count
        );
    }

    public int getCount() {

        return count;
    }
}

class MyThread extends Thread {

    private Counter counter;

    public MyThread(Counter counter) {

        this.counter = counter;
    }

    @Override
    public void run() {

        for (int i = 0; i < 5; i++) {

            counter.increment();

        }
    }
}

public class SynchronizationDemo {

    public static void main(String[] args)
            throws InterruptedException {

        Counter counter = new Counter();

        MyThread t1 =
                new MyThread(counter);

        MyThread t2 =
                new MyThread(counter);

        t1.setName("Thread-1");

        t2.setName("Thread-2");

        t1.start();

        t2.start();

        t1.join();

        t2.join();

        System.out.println(
                "Final Count = "
                + counter.getCount()
        );
    }
}
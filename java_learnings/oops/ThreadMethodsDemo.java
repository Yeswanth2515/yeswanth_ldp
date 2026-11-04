package oops;
class MyThread extends Thread {

    @Override
    public void run() {

        try {

            for (int i = 1; i <= 5; i++) {

                System.out.println(
                    getName() + " : " + i
                );

                Thread.sleep(1000);

            }

        } catch (InterruptedException e) {

            e.printStackTrace();

        }
    }
}

public class ThreadMethodsDemo {

    public static void main(String[] args)
            throws InterruptedException {

        MyThread thread =
                new MyThread();

        // Change thread name
        thread.setName("Download Thread");

        System.out.println(
            "Current Thread : "
            + Thread.currentThread().getName()
        );

        System.out.println(
            "Thread Alive Before Start : "
            + thread.isAlive()
        );

        thread.start();

        System.out.println(
            "Thread Alive After Start : "
            + thread.isAlive()
        );

        // Wait for child thread
        thread.join();

        System.out.println(
            "Thread Alive After Completion : "
            + thread.isAlive()
        );

        System.out.println(
            "Main Thread Finished"
        );
    }
}
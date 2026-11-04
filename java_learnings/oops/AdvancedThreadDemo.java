package oops;
// ==========================================
// ADVANCED THREAD DEMO
//
// Covers:
// 1. Thread Priority
// 2. Daemon Thread
// 3. wait()
// 4. notify()
// 5. notifyAll()
// ==========================================


// ==========================================
// DEMO 1
// Thread Priority
// ==========================================

class PriorityThread extends Thread {

    PriorityThread(String name) {

        setName(name);
    }

    @Override
    public void run() {

        System.out.println(
                getName()
                + " | Priority = "
                + getPriority()
        );
    }
}


// ==========================================
// DEMO 2
// Daemon Thread
// ==========================================

class DaemonThread extends Thread {

    @Override
    public void run() {

        int count = 1;

        while (count <= 5) {

            System.out.println(
                    "Daemon Thread Running..."
            );

            try {

                Thread.sleep(1000);

            } catch (InterruptedException e) {

                e.printStackTrace();

            }

            count++;
        }
    }
}


// ==========================================
// DEMO 3
// wait(), notify(), notifyAll()
// ==========================================

class SharedResource {

    // Thread waits here
    synchronized void waitMethod()
            throws InterruptedException {

        System.out.println(
                Thread.currentThread().getName()
                        + " is waiting..."
        );

        wait();

        System.out.println(
                Thread.currentThread().getName()
                        + " resumed execution."
        );
    }


    // Wake one waiting thread
    synchronized void notifyMethod() {

        System.out.println(
                "notify() called"
        );

        notify();
    }


    // Wake all waiting threads
    synchronized void notifyAllMethod() {

        System.out.println(
                "notifyAll() called"
        );

        notifyAll();
    }
}


// Waiting Thread

class WaitingThread extends Thread {

    private SharedResource resource;

    WaitingThread(
            String name,
            SharedResource resource
    ) {

        setName(name);

        this.resource = resource;
    }

    @Override
    public void run() {

        try {

            resource.waitMethod();

        } catch (InterruptedException e) {

            e.printStackTrace();

        }
    }
}


// ==========================================
// MAIN CLASS
// ==========================================

public class AdvancedThreadDemo {

    public static void main(String[] args)
            throws InterruptedException {

        // ==================================
        // 1. THREAD PRIORITY
        // ==================================

        System.out.println(
                "========== THREAD PRIORITY =========="
        );

        PriorityThread t1 =
                new PriorityThread("Low Priority");

        PriorityThread t2 =
                new PriorityThread("High Priority");

        t1.setPriority(Thread.MIN_PRIORITY);

        t2.setPriority(Thread.MAX_PRIORITY);

        t1.start();

        t2.start();

        t1.join();

        t2.join();



        // ==================================
        // 2. DAEMON THREAD
        // ==================================

        System.out.println(
                "\n========== DAEMON THREAD =========="
        );

        DaemonThread daemon =
                new DaemonThread();

        daemon.setDaemon(true);

        daemon.start();

        Thread.sleep(3000);

        System.out.println(
                "Main Thread Continues..."
        );



        // ==================================
        // 3. wait() & notify()
        // ==================================

        System.out.println(
                "\n========== WAIT / NOTIFY =========="
        );

        SharedResource resource =
                new SharedResource();

        WaitingThread waitingThread =
                new WaitingThread(
                        "Thread-1",
                        resource
                );

        waitingThread.start();

        Thread.sleep(2000);

        synchronized (resource) {

            resource.notifyMethod();

        }

        waitingThread.join();



        // ==================================
        // 4. wait() & notifyAll()
        // ==================================

        System.out.println(
                "\n========== NOTIFY ALL =========="
        );

        WaitingThread t3 =
                new WaitingThread(
                        "Thread-A",
                        resource
                );

        WaitingThread t4 =
                new WaitingThread(
                        "Thread-B",
                        resource
                );

        t3.start();

        t4.start();

        Thread.sleep(2000);

        synchronized (resource) {

            resource.notifyAllMethod();

        }

        t3.join();

        t4.join();



        System.out.println(
                "\nProgram Finished."
        );
    }
}
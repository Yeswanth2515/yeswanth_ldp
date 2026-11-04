package yeswanth.assignment;
class Link<T> {

    T data;
    Link<T> next;

    Link(T data) {
        this.data = data;
    }
}


class SList<T> {

    Link<T> head;

    public SListIterator<T> iterator() {
        return new SListIterator<>(this);
    }

    public String toString() {

        StringBuilder result = new StringBuilder("[");
        Link<T> current = head;

        while (current != null) {
            result.append(current.data);

            if (current.next != null)
                result.append(", ");

            current = current.next;
        }

        return result.append("]").toString();
    }
}


class SListIterator<T> {

    private SList<T> list;
    private Link<T> current;
    private Link<T> previous;

    SListIterator(SList<T> list) {
        this.list = list;
    }

    public void add(T data) {

        Link<T> newLink = new Link<>(data);

        if (list.head == null) {
            list.head = newLink;
        } else {
            current.next = newLink;
        }

        previous = current;
        current = newLink;
    }

    public void remove() {

        if (current == null)
            return;

        if (previous == null)
            list.head = current.next;
        else
            previous.next = current.next;

        current = current.next;
    }
}


public class SListDemo {

    public static void main(String[] args) {

        SList<Integer> list = new SList<>();

        SListIterator<Integer> it = list.iterator();

        it.add(10);
        it.add(20);
        it.add(30);

        System.out.println(list);

        it.remove();

        System.out.println(list);
    }
}
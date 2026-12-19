package lab;

import java.util.*;

// Shembull i pavarur. Të dhënat jetojnë vetëm gjatë ekzekutimit.
public class LspLab {

    static final Student Student1 = new Student("Student1", "STUDENT");

    static String euros(int cents) {
        return String.format(Locale.ROOT, "%d,%02d €", cents / 100, cents % 100);
    }

    static void check(boolean ok, String message) {
        if (!ok) throw new AssertionError(message);
    }

    static Pricing configure() {
        Pricing p = new Pricing();
        p.register("STUDENT", c -> (int)(c * 90L / 100));
        p.register("PROFESSOR", c -> (int)(c * 80L / 100));
        p.register("ALUMNI", c -> (int)(c * 85L / 100));
        return p;
    }

    static int checkContract(PaymentPort port) {
        int errors = 0;
        for (int c : List.of(9000, 1, 99, 100, 0, -1)) {
            boolean expected = c > 0;
            boolean actual = port.charge(c);
            if (actual != expected) errors++;
            System.out.printf("%-8s %5d centë  pritet %-5b  rezultati %-5b  %s%n",
                port.getClass().getSimpleName(), c, expected, actual,
                actual == expected ? "OK" : "SHKELJE");
        }
        return errors;
    }

    public static void main(String[] args) {
        Card card = new Card();
        ReservationService service = new ReservationService(card);
        Course course = service.course;
        Pricing pricing = service.pricing;
        List<Reservation> rows = service.store.rows;
        List<String> messages = service.notifier.messages;
        List<Integer> charges = card.charges;

        System.out.println("Java Advanced   100,00 €   1 vend i lirë");
        String first = service.reserve(Student1);
        check(first.equals("CONFIRMED"), "Rezervimi i Student1");
        System.out.println(first + "   " + messages.get(0));
        String second = service.reserve(new Student("Student2", "STANDARD"));
        System.out.println("Student2   " + second + "   vende të lira " + course.seats);
        check(second.equals("FULL") && course.seats == 0, "Kapaciteti");
        check(charges.equals(List.of(9000)), "Duhet vetëm një pagesë prej 90 €");
        check(rows.equals(List.of(new Reservation("Student1", "Java Advanced", 9000))), "Ruajtja");
        check(messages.equals(List.of("Student1, Java Advanced u konfirmua për 90,00 €")), "SMS");

        int cardErrors = checkContract(new Card());
        int voucherErrors = checkContract(new Voucher());
        System.out.println("Shkelje në rastet e provuara " + (cardErrors + voucherErrors));


        // Bursa mbulon 99,99 €. Student2 duhet të paguajë vetëm një cent.
        ReservationService grant = new ReservationService(new Voucher());
        grant.pricing.register("GRANT", c -> 1);
        String result = grant.reserve(new Student("Student2", "GRANT"));
        System.out.println("Student2 me kupon, 0,01 €  " + result + ", vende të lira " + grant.course.seats);
        System.out.println("Rezervime " + grant.store.count() + ", SMS " + grant.notifier.messages.size());
        check(cardErrors + voucherErrors == 0, "Kontrata e pagesës");
        check(result.equals("CONFIRMED") && grant.course.seats == 0
            && grant.store.count() == 1 && grant.store.rows.get(0).cents() == 1
            && grant.notifier.messages.size() == 1, "Gjendja pas kuponit");
    }
}

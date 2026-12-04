import org.hibernate.Session;
import org.hibernate.SessionFactory;
import org.hibernate.cfg.Configuration;

public class Main {

    public static void main(String[] args) {

        SessionFactory factory =
            new Configuration()
                .configure("hibernate.cfg.xml")
                .addAnnotatedClass(Employee.class)
                .buildSessionFactory();

        Session session = factory.openSession();

        session.beginTransaction();

        Employee emp =
            new Employee(101, "Rahul", 50000);

        session.persist(emp);

        session.getTransaction().commit();

        session.close();
        factory.close();
    }
}
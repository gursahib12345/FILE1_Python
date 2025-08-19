import java.util.Scanner;
class div7orlast5{
    public static void main(String args[]){
       Scanner sc=new Scanner(System.in);
       int n=sc.nextInt();
       if(n%7==0||n%10==5){
        System.out.println("condition is true");

       }
       else{
        System.out.println("condition is false");
       }

    }
}

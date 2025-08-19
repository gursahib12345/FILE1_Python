import java.util.Scanner;
class div3andlast4{
    public static void main(String args[]){
       Scanner sc=new Scanner(System.in);
       int n=sc.nextInt();
       if(n%3==0&&n%10==4){
        System.out.println("condition is true");

       }
       else{
        System.out.println("condition is false");
       }

    }
}


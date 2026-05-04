java -version

sudo apt update
sudo apt install default-jdk

nano TACGenerator.java



javac TACGenerator.java

java TACGenerator


# Example Run
Enter expression: a+b*c

Output:

t1 = b * c
t2 = a + t1

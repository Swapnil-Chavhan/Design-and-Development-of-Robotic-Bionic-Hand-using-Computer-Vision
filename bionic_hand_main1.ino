#include <Servo.h>
 
Servo servo1, servo2, servo3, servo4, servo5;
 
void setup() {
  Serial.begin(9600);
 
  servo1.attach(3);   // Thumb
  servo2.attach(5);   // Index
  servo3.attach(6);   // Middle
  servo4.attach(9);   // Ring
  servo5.attach(10);  // Little
 
  // Initial open position
  setFingers("11111");
}
 
void loop() {
  if (Serial.available() >= 5) {
    String command = "";
    while (command.length() < 5 && Serial.available()) {
      char c = Serial.read();
      if (c == '0' || c == '1') {
        command += c;
      }
    }
 
    if (command.length() == 5) {
      setFingers(command);
    }   
  }
}
 
void setFingers(String state) {
  // Adjust angles as needed
  servo1.write(state[0] == '1' ? 90 : 0);    // Thumb
  servo2.write(state[1] == '1' ? 0 : 120);   // Index
  servo3.write(state[2] == '1' ? 0 : 120);   // Middle
  servo4.write(state[3] == '1' ? 170 : 90);  // Ring
  servo5.write(state[4] == '1' ? 170 : 90);  // Little
}

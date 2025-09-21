#!/usr/bin/env python3

## Simple talker demo that published std_msgs/Strings messages
## to the 'chatter' topic

import rospy
from std_msgs.msg import String

def talker():
    pub = rospy.Publisher('chatter', String, queue_size=10) # defining the publisher by topic, message type
    rospy.init_node('talker')   # defining the ros node - publish node
    rate = rospy.Rate(2) # 10hz # frequency in which to publish
    while not rospy.is_shutdown():
        segundos = int(rospy.get_time())
        anos = int(float(segundos)/60/60/24/365)
        hello_str = "Anos des do inicio da contagem: %s" % anos # variable
        rospy.loginfo(hello_str)    # to print on ther terminal
        pub.publish(hello_str)  # publishing
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass

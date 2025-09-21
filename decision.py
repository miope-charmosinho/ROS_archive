#!/usr/bin/env python3

import rospy
from std_msgs.msg import String

def callback(data):
    if (int(data.data) < 18):
        rospy.loginfo("\n\nN pode beber\n")
    else:
        rospy.loginfo("\n\nJá ta podendo (^-^)")

def answer():
    rospy.init_node('listener', anonymous=True)

    rospy.Subscriber('chat', String, callback)

    rospy.spin()

if __name__ == '__main__':
    answer()
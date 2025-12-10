using UnityEngine;
using Unity.Robotics.ROSTCPConnector;
using RosMessageTypes.Sensor;
using RosMessageTypes.Tf2;
using System;
using System.Collections.Generic;

public class RobotStateVisualizer : MonoBehaviour
{
    ROSConnection ros;
    public string jointStateTopic = "/joint_states";
    public string tfTopic = "/tf";

    // Dictionary to hold references to all controllable joints by name
    Dictionary<string, ArticulationBody> robotJoints;

    // Start is called before the first frame update
    void Start()
    {
        ros = ROSConnection.Get  Instance();
        ros.Subscribe<JointStateMsg>(jointStateTopic, JointStateCallback);
        // Note: TF messages are handled differently, often through the TFSystem in Unity Robotics

        // Initialize dictionary of robot joints
        robotJoints = new Dictionary<string, ArticulationBody>();
        // Find all ArticulationBody components in the children of this GameObject (assuming this script is on the root of the robot model)
        ArticulationBody[] articulationBodies = GetComponentsInChildren<ArticulationBody>();
        foreach (ArticulationBody joint in articulationBodies)
        {
            if (joint.isRoot) continue; // Skip the root body if it's an ArticulationBody
            robotJoints.Add(joint.name, joint);
        }

        Debug.Log("RobotStateVisualizer: Subscribed to ROS topics. Found " + robotJoints.Count + " joints.");
    }

    void JointStateCallback(JointStateMsg jointStateMsg)
    {
        // Debug.Log("Received JointState message. Joints: " + string.Join(", ", jointStateMsg.name));

        for (int i = 0; i < jointStateMsg.name.Length; i++)
        {
            string jointName = jointStateMsg.name[i];
            if (robotJoints.TryGetValue(jointName, out ArticulationBody joint))
            {
                // Assuming jointStateMsg.position contains the target position for revolute joints
                if (joint.jointType == ArticulationJointType.RevoluteJoint || joint.jointType == ArticulationJointType.SphericalJoint)
                {
                    var drive = joint.xDrive;
                    drive.target = (float)Math.Rad2Deg(jointStateMsg.position[i]); // Convert radians to degrees for Unity
                    joint.xDrive = drive;
                }
                // Add logic for other joint types (e.g., PrismaticJoint) if needed
            }
            else
            {
                // Debug.LogWarning("RobotStateVisualizer: Joint not found in Unity model: " + jointName);
            }
        }
    }
}

/*
 * rvo3d_bindings.cpp
 * Python bindings for RVO2-3D Library using PyBind11
 *
 * Created by: nicrf
 * With assistance from: Claude AI (Anthropic)
 * Date: 2024-11-09
 */

#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <tuple>

// RVO2-3D headers
#include "../RVO2-3D-src/src/RVOSimulator.h"
#include "../RVO2-3D-src/src/Vector3.h"

namespace py = pybind11;

// Helper function to convert Vector3 to Python tuple
std::tuple<float, float, float> vector3_to_tuple(const RVO::Vector3& v) {
    return std::make_tuple(v.x(), v.y(), v.z());
}

// Helper function to convert Python tuple to Vector3
RVO::Vector3 tuple_to_vector3(const std::tuple<float, float, float>& t) {
    return RVO::Vector3(std::get<0>(t), std::get<1>(t), std::get<2>(t));
}

PYBIND11_MODULE(rvo3d, m) {
    m.doc() = "Python bindings for RVO2-3D (Reciprocal Velocity Obstacles in 3D)";

    // Vector3 class bindings
    py::class_<RVO::Vector3>(m, "Vector3")
        .def(py::init<>())
        .def(py::init<float, float, float>())
        .def(py::init<const RVO::Vector3&>())
        .def("x", &RVO::Vector3::x, "Get x coordinate")
        .def("y", &RVO::Vector3::y, "Get y coordinate")
        .def("z", &RVO::Vector3::z, "Get z coordinate")
        .def("__repr__", [](const RVO::Vector3& v) {
            return "Vector3(" + std::to_string(v.x()) + ", " +
                   std::to_string(v.y()) + ", " + std::to_string(v.z()) + ")";
        });

    // RVOSimulator class bindings
    py::class_<RVO::RVOSimulator>(m, "RVOSimulator")
        // Constructors
        .def(py::init<>())
        .def(py::init<float, float, std::size_t, float, float, float, const RVO::Vector3&>(),
             py::arg("timeStep"),
             py::arg("neighborDist"),
             py::arg("maxNeighbors"),
             py::arg("timeHorizon"),
             py::arg("radius"),
             py::arg("maxSpeed"),
             py::arg("velocity") = RVO::Vector3())

        // Add agent methods
        .def("addAgent",
             py::overload_cast<const RVO::Vector3&>(&RVO::RVOSimulator::addAgent),
             py::arg("position"),
             "Add agent with default parameters")
        .def("addAgent",
             py::overload_cast<const RVO::Vector3&, float, std::size_t, float, float, float, const RVO::Vector3&>(
                 &RVO::RVOSimulator::addAgent),
             py::arg("position"),
             py::arg("neighborDist"),
             py::arg("maxNeighbors"),
             py::arg("timeHorizon"),
             py::arg("radius"),
             py::arg("maxSpeed"),
             py::arg("velocity") = RVO::Vector3(),
             "Add agent with custom parameters")

        // Simulation control
        .def("doStep", &RVO::RVOSimulator::doStep, "Perform one simulation step")
        .def("removeAgent", &RVO::RVOSimulator::removeAgent, py::arg("agentNo"), "Remove agent from simulation")

        // Getters for agent properties
        .def("getAgentPosition", &RVO::RVOSimulator::getAgentPosition, py::arg("agentNo"),
             py::return_value_policy::reference,
             "Get agent position")
        .def("getAgentVelocity", &RVO::RVOSimulator::getAgentVelocity, py::arg("agentNo"),
             py::return_value_policy::reference,
             "Get agent velocity")
        .def("getAgentPrefVelocity", &RVO::RVOSimulator::getAgentPrefVelocity, py::arg("agentNo"),
             py::return_value_policy::reference,
             "Get agent preferred velocity")
        .def("getAgentRadius", &RVO::RVOSimulator::getAgentRadius, py::arg("agentNo"),
             "Get agent radius")
        .def("getAgentMaxSpeed", &RVO::RVOSimulator::getAgentMaxSpeed, py::arg("agentNo"),
             "Get agent max speed")
        .def("getAgentNeighborDist", &RVO::RVOSimulator::getAgentNeighborDist, py::arg("agentNo"),
             "Get agent neighbor distance")
        .def("getAgentMaxNeighbors", &RVO::RVOSimulator::getAgentMaxNeighbors, py::arg("agentNo"),
             "Get agent max neighbors")
        .def("getAgentTimeHorizon", &RVO::RVOSimulator::getAgentTimeHorizon, py::arg("agentNo"),
             "Get agent time horizon")
        .def("getAgentNumAgentNeighbors", &RVO::RVOSimulator::getAgentNumAgentNeighbors, py::arg("agentNo"),
             "Get number of agent neighbors")
        .def("getAgentAgentNeighbor", &RVO::RVOSimulator::getAgentAgentNeighbor,
             py::arg("agentNo"), py::arg("neighborNo"),
             "Get agent neighbor index")
        .def("getAgentNumORCAPlanes", &RVO::RVOSimulator::getAgentNumORCAPlanes, py::arg("agentNo"),
             "Get number of ORCA planes")

        // Setters for agent properties
        .def("setAgentPosition", &RVO::RVOSimulator::setAgentPosition,
             py::arg("agentNo"), py::arg("position"),
             "Set agent position")
        .def("setAgentVelocity", &RVO::RVOSimulator::setAgentVelocity,
             py::arg("agentNo"), py::arg("velocity"),
             "Set agent velocity")
        .def("setAgentPrefVelocity", &RVO::RVOSimulator::setAgentPrefVelocity,
             py::arg("agentNo"), py::arg("prefVelocity"),
             "Set agent preferred velocity")
        .def("setAgentRadius", &RVO::RVOSimulator::setAgentRadius,
             py::arg("agentNo"), py::arg("radius"),
             "Set agent radius")
        .def("setAgentMaxSpeed", &RVO::RVOSimulator::setAgentMaxSpeed,
             py::arg("agentNo"), py::arg("maxSpeed"),
             "Set agent max speed")
        .def("setAgentNeighborDist", &RVO::RVOSimulator::setAgentNeighborDist,
             py::arg("agentNo"), py::arg("neighborDist"),
             "Set agent neighbor distance")
        .def("setAgentMaxNeighbors", &RVO::RVOSimulator::setAgentMaxNeighbors,
             py::arg("agentNo"), py::arg("maxNeighbors"),
             "Set agent max neighbors")
        .def("setAgentTimeHorizon", &RVO::RVOSimulator::setAgentTimeHorizon,
             py::arg("agentNo"), py::arg("timeHorizon"),
             "Set agent time horizon")
        .def("setAgentDefaults", &RVO::RVOSimulator::setAgentDefaults,
             py::arg("neighborDist"),
             py::arg("maxNeighbors"),
             py::arg("timeHorizon"),
             py::arg("radius"),
             py::arg("maxSpeed"),
             py::arg("velocity") = RVO::Vector3(),
             "Set default agent parameters")

        // Global simulation properties
        .def("getTimeStep", &RVO::RVOSimulator::getTimeStep, "Get simulation time step")
        .def("setTimeStep", &RVO::RVOSimulator::setTimeStep, py::arg("timeStep"), "Set simulation time step")
        .def("getGlobalTime", &RVO::RVOSimulator::getGlobalTime, "Get global simulation time")
        .def("getNumAgents", &RVO::RVOSimulator::getNumAgents, "Get number of agents");

    // Constants
    m.attr("RVO3D_ERROR") = RVO::RVO3D_ERROR;

    m.attr("__version__") = "1.0.0";
    m.attr("__author__") = "nicrf (bindings), UNC Chapel Hill (RVO2-3D library)";
}

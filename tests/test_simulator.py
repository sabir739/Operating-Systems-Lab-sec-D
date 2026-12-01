import unittest
from os_sim.scheduling import Process, fcfs, sjf_non_preemptive, round_robin
from os_sim.memory import allocate
from os_sim.deadlock import bankers_algorithm
from os_sim.disk import fcfs as disk_fcfs, sstf, scan

class TestScheduling(unittest.TestCase):
    def setUp(self):
        self.p = [Process("P1",0,5), Process("P2",1,3)]
    def test_fcfs_waiting(self):
        self.assertEqual(fcfs(self.p)["average_waiting"], 2.0)
    def test_sjf_runs_short_job_first_when_both_ready(self):
        result = sjf_non_preemptive(self.p)
        self.assertEqual(result["processes"][1]["pid"], "P2")
    def test_round_robin(self):
        self.assertEqual(len(round_robin(self.p,2)["processes"]), 2)
    def test_invalid_quantum(self):
        with self.assertRaises(ValueError): round_robin(self.p,0)

class TestMemory(unittest.TestCase):
    def test_first_fit(self):
        result = allocate([100,500],[200],"first")
        self.assertEqual(result["allocations"][0]["block"],2)
    def test_invalid_strategy(self):
        with self.assertRaises(ValueError): allocate([10],[5],"random")

class TestDeadlock(unittest.TestCase):
    def test_safe_state(self):
        result = bankers_algorithm([1],[[0],[1]],[[1],[1]])
        self.assertTrue(result["safe"])
    def test_unsafe_state(self):
        result = bankers_algorithm([0],[[0]],[[1]])
        self.assertFalse(result["safe"])

class TestDisk(unittest.TestCase):
    def test_fcfs_movement(self):
        self.assertEqual(disk_fcfs([10,20],5,30)["total_movement"],15)
    def test_sstf(self):
        self.assertEqual(sstf([10,20],5,30)["order"][0],10)
    def test_invalid_track(self):
        with self.assertRaises(ValueError): scan([40],5,30)

if __name__ == "__main__":
    unittest.main()

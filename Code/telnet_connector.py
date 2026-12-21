#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 11 13:27:31 2026
"""

import socket

sock = socket.socket()

sock.connect(("192.168.11.1", 23))

recieved = sock.recv(100)
sent = sock.send(b"root\n")
recieved_2 = sock.recv(100)

sock.close()
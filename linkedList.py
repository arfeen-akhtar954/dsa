# SINGLY LINKED LIST
# class Node():
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# def deleteHead(head):
#     if head is None:
#         return None
#     head=head.next
#     return head
    
# def deleteTail(head):
#     if head is None:
#         return None
#     if head.next is None:
#         return None
#     temp=head
#     while temp.next.next is not None:
#         temp=temp.next
#     temp.next=None
#     return head

# def deleteKthElement(head, k):
#     if head is None:
#         return None
#     if k==1:
#         head=head.next
#         return head
#     temp=head
#     for i in range(k-2):
#         temp=temp.next
#     temp.next=temp.next.next
#     return head

# def insertHead(head, value):
#     newNode=Node(value)
#     if head is None:
#         head=newNode
#         return head
#     newNode.next=head
#     head=newNode
#     return head
    
# def insertTail(head, val):
#     newNode=Node(val)
#     if head is None:
#         head=newNode
#         return head
#     temp=head
#     while temp.next is not None:
#         temp=temp.next
#     temp.next=newNode
#     return head

# def insertkth(head, value, k):
#     newNode=Node(value)
#     if head is None:
#         return None
#     if k==1:
#         newNode.next=head
#         return head
#     temp=head
#     for i in range(k-2):
#         temp=temp.next
#     newNode.next=temp.next
#     temp.next=newNode
#     return head

# def insertbeforeX(head, value, X):
#     if head is None:
#         return None
    
#     newNode=Node(value)

#     if head.data==X:
#         newNode.next=head
#         return newNode
    
#     temp=head
#     while temp.next is not None and temp.next.data != X:
#         temp=temp.next
#     if temp.next is None:
#         return head
    
#     newNode.next=temp.next
#     temp.next=newNode

#     return head

# def deleteValue(head, X):
#     if head is None:
#         return None
#     if X==head.data:
#         head=head.next
#         return head
#     temp=head
#     while temp.next.data is not X:
#         temp=temp.next
#     temp.next=temp.next.next
#     return head

# def traversal(head):
#     arr=[]
#     temp=head
#     while temp is not None:
#         arr.append(temp.data)
#         temp=temp.next
#     return arr

# head=Node(10)
# second=Node(20)
# third=Node(30)

# head.next=second
# second.next=third

# print(traversal(head))
# head=insertbeforeX(head,90, 50)
# print(traversal(head))

# DOUBLY LINKED LIST
class Node:
    def __init__(self, data):
        self.data=data
        self.prev=None
        self.next=None
def convertArraytoDLL(arr):
        if len(arr)==0:
            return None
        head=Node(arr[0])
        temp=head
        for i in range(1, len(arr)):
            newNode=Node(arr[i])
            temp.next=newNode
            newNode.prev=temp
            temp=newNode
        return head     
def traversal(head):
    temp=head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next                                            
arr=[10, 20, 30, 40]
print(arr)
head=convertArraytoDLL(arr)
traversal(head)
        
from django.test import TestCase
from django.utils import timezone
from django.urls import reverse
from .models import Todo

class TodoModelTest(TestCase):
    def test_create_todo_with_all_fields(self):
        """Test creating a Todo with all fields"""
        title = "Test TODO"
        description = "This is a test TODO item"
        due_date = timezone.now().date()
        
        todo = Todo.objects.create(
            title=title,
            description=description,
            due_date=due_date,
            is_completed=False
        )
        
        # Check that the todo was created
        self.assertEqual(todo.title, title)
        self.assertEqual(todo.description, description)
        self.assertEqual(todo.due_date, due_date)
        self.assertFalse(todo.is_completed)
        
        # Check that timestamps were set
        self.assertIsNotNone(todo.created_at)
        self.assertIsNotNone(todo.updated_at)
        
        # Check string representation
        self.assertEqual(str(todo), title)
        
        # Check that it's in the database
        todos = Todo.objects.all()
        self.assertEqual(todos.count(), 1)

class TodoViewTest(TestCase):
    def test_home_page_rendering(self):
        """Test successful rendering of home page"""
        # Create some test todos
        Todo.objects.create(title="Test TODO 1", description="Description 1")
        Todo.objects.create(title="Test TODO 2", description="Description 2")
        
        # Get the home page
        response = self.client.get(reverse('home'))
        
        # Check that the response is successful
        self.assertEqual(response.status_code, 200)
        
        # Check that the correct template is used
        self.assertTemplateUsed(response, 'todos/home.html')
        
        # Check that todos are in the context
        self.assertIn('todos', response.context)
        
        # Check that all todos are displayed
        todos = response.context['todos']
        self.assertEqual(todos.count(), 2)
        
        # Check that today's date is in the context
        self.assertIn('today', response.context)
        
    def test_404_for_nonexistent_todo(self):
        """Test 404 error for non-existent todo"""
        # Try to access a todo that doesn't exist
        response = self.client.get(reverse('todo_detail', args=[999]))
        
        # Check that we get a 404 response
        self.assertEqual(response.status_code, 404)
